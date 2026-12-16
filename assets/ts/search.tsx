interface pageData {
    title: string,
    date: string,
    permalink: string,
    content: string,
    image?: string,
    categories: string[],
    tags: string[],
    preview: string,
    matchCount: number
}

interface match {
    start: number,
    end: number
}

/**
 * Escape HTML tags as HTML entities
 * Edited from:
 * @link https://stackoverflow.com/a/5499821
 */
const tagsToReplace = {
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    '…': '&hellip;'
};

function replaceTag(tag: string) {
    return (tagsToReplace as Record<string, string>)[tag] || tag;
}

function replaceHTMLEnt(str: string) {
    return str.replace(/[&<>"]/g, replaceTag);
}

function escapeRegExp(string: string) {
    return string.replace(/[.*+\-?^${}()|[\]\\]/g, '\\$&');
}

class Search {
    private data: pageData[];
    private dataPromise: Promise<pageData[]>;
    private form: HTMLFormElement;
    private input: HTMLInputElement;
    private list: HTMLDivElement;
    private resultTitle: HTMLHeadingElement;
    private resultTitleTemplate: string;
    private container: HTMLDivElement;
    private filters: HTMLElement | null;
    private categoryColors: Record<string, string>;
    private selectedCategories = new Set<string>();
    private selectedTags = new Set<string>();
    private categoryMode: 'AND' | 'OR' = 'OR';
    private tagMode: 'AND' | 'OR' = 'AND';
    private searchVersion = 0;

    constructor({ form, input, list, resultTitle, resultTitleTemplate }: {
        form: HTMLFormElement,
        input: HTMLInputElement,
        list: HTMLDivElement,
        resultTitle: HTMLHeadingElement,
        resultTitleTemplate: string
    }) {
        this.form = form;
        this.input = input;
        this.list = list;
        this.resultTitle = resultTitle;
        this.resultTitleTemplate = resultTitleTemplate;
        this.container = list.parentElement as HTMLDivElement;
        this.filters = form.querySelector('.search-filters');
        this.categoryColors = JSON.parse(form.dataset.categoryColors || '{}');
        this.bindQueryStringChange();
        this.bindSearchForm();
        this.bindFilters();
        this.handleQueryString(true);
        if (this.filters) {
            this.getData().then(data => this.renderFilters(data)).catch(error => this.showError(error));
        }
    }

    /**
     * Processes search matches
     * @param str original text
     * @param matches array of matches
     * @param ellipsis whether to add ellipsis to the end of each match
     * @param charLimit max length of preview string
     * @param offset how many characters before and after the match to include in preview
     * @returns preview string
     */
    private static processMatches(str: string, matches: match[], ellipsis: boolean = true, charLimit = 140, offset = 20): string {
        matches.sort((a, b) => {
            return a.start - b.start;
        });

        let i = 0,
            lastIndex = 0,
            charCount = 0;

        const resultArray: string[] = [];

        while (i < matches.length) {
            const item = matches[i];

            /// item.start >= lastIndex (equal only for the first iteration)
            /// because of the while loop that comes after, iterating over variable j

            if (ellipsis && item.start - offset > lastIndex) {
                resultArray.push(`${replaceHTMLEnt(str.substring(lastIndex, lastIndex + offset))} [...] `);
                resultArray.push(`${replaceHTMLEnt(str.substring(item.start - offset, item.start))}`);
                charCount += offset * 2;
            }
            else {
                /// If the match is too close to the end of last match, don't add ellipsis
                resultArray.push(replaceHTMLEnt(str.substring(lastIndex, item.start)));
                charCount += item.start - lastIndex;
            }

            let j = i + 1,
                end = item.end;

            /// Include as many matches as possible
            /// [item.start, end] is the range of the match
            while (j < matches.length && matches[j].start <= end) {
                end = Math.max(matches[j].end, end);
                ++j;
            }

            resultArray.push(`<mark>${replaceHTMLEnt(str.substring(item.start, end))}</mark>`);
            charCount += end - item.start;

            i = j;
            lastIndex = end;

            if (ellipsis && charCount > charLimit) break;
        }

        /// Add the rest of the string
        if (lastIndex < str.length) {
            let end = str.length;
            if (ellipsis) end = Math.min(end, lastIndex + offset);

            resultArray.push(`${replaceHTMLEnt(str.substring(lastIndex, end))}`);

            if (ellipsis && end != str.length) {
                resultArray.push(` [...]`);
            }
        }

        return resultArray.join('');
    }

    private async searchKeywords(keywords: string[]) {
        const rawData = await this.getData();
        const results: pageData[] = [];

        const regex = new RegExp(keywords.filter(v => v.trim() !== '').map(escapeRegExp).join('|'), 'gi');

        for (const item of rawData) {
            const titleMatches: match[] = [],
                contentMatches: match[] = [];

            let result = {
                ...item,
                preview: '',
                matchCount: 0
            }

            const contentMatchAll = item.content.matchAll(regex);
            for (const match of Array.from(contentMatchAll)) {
                contentMatches.push({
                    start: match.index,
                    end: match.index + match[0].length
                });
            }

            const titleMatchAll = item.title.matchAll(regex);
            for (const match of Array.from(titleMatchAll)) {
                titleMatches.push({
                    start: match.index,
                    end: match.index + match[0].length
                });
            }

            result.title = titleMatches.length > 0
                ? Search.processMatches(result.title, titleMatches, false)
                : replaceHTMLEnt(result.title);
            if (contentMatches.length > 0) {
                result.preview = Search.processMatches(result.content, contentMatches);
            }
            else {
                /// If there are no matches in the content, use the first 140 characters as preview
                result.preview = replaceHTMLEnt(result.content.substring(0, 140));
            }

            result.matchCount = titleMatches.length + contentMatches.length;
            if (result.matchCount > 0) results.push(result);
        }

        /// Result with more matches appears first
        return results.sort((a, b) => {
            return b.matchCount - a.matchCount;
        });
    }

    private async doSearch() {
        const version = ++this.searchVersion;
        const query = this.input.value.trim();
        const categories = new Set(this.selectedCategories);
        const tags = new Set(this.selectedTags);
        const categoryMode = this.categoryMode;
        const tagMode = this.tagMode;

        if (!query && !categories.size && !tags.size) {
            this.clear();
            return;
        }

        const startTime = performance.now();
        let results: pageData[];
        try {
            results = query
                ? await this.searchKeywords(query.split(' '))
                : (await this.getData()).map(item => ({
                    ...item,
                    title: replaceHTMLEnt(item.title),
                    preview: replaceHTMLEnt(item.content.substring(0, 140)),
                    matchCount: 0
                }));
        } catch (error) {
            if (version === this.searchVersion) {
                this.clear();
                this.showError(error);
            }
            return;
        }
        if (version !== this.searchVersion) return;
        results = results.filter(item =>
            Search.matchesTaxonomy(item.categories, categories, categoryMode) &&
            Search.matchesTaxonomy(item.tags, tags, tagMode));
        this.clear();

        for (const item of results) {
            this.list.append(Search.render(item));
        }

        const endTime = performance.now();

        this.resultTitle.innerText = this.generateResultTitle(results.length, ((endTime - startTime) / 1000).toPrecision(1));

        this.container?.classList.remove('hidden');
    }

    private generateResultTitle(resultLen: number, time: string) {
        return this.resultTitleTemplate.replace("#PAGES_COUNT", resultLen.toString()).replace("#TIME_SECONDS", time);
    }

    public async getData() {
        if (!this.dataPromise) {
            this.dataPromise = (async () => {
                const jsonURL = this.form.dataset.json;
                if (!jsonURL) throw new Error('URL dell’indice di ricerca mancante');
                const response = await fetch(jsonURL);
                if (!response.ok) throw new Error(`HTTP ${response.status}`);
                const data: pageData[] = await response.json();
                const parser = new DOMParser();
                for (const item of data) {
                    item.content = parser.parseFromString(item.content, 'text/html').body.innerText;
                }
                this.data = data;
                return data;
            })();
        }
        return this.dataPromise;
    }

    private bindSearchForm() {
        const eventHandler = (e: Event) => {
            e.preventDefault();
            this.updateQueryString();
            this.updateReset();
            this.doSearch();
        }

        this.input.addEventListener('input', eventHandler);
        this.input.addEventListener('compositionend', eventHandler);
        this.form.addEventListener('submit', eventHandler);
    }

    private clear() {
        this.list.innerHTML = '';
        this.resultTitle.innerText = '';
        this.container.classList.add('hidden');
    }

    private bindQueryStringChange() {
        window.addEventListener('popstate', (e) => {
            this.handleQueryString()
        })
    }

    private handleQueryString(preserveInput = false) {
        const pageURL = new URL(window.location.toString());
        this.input.value = pageURL.searchParams.get('q') ?? pageURL.searchParams.get('keyword') ?? (preserveInput ? this.input.value : '');
        if (this.filters) {
            const readSet = (key: string) => new Set((pageURL.searchParams.get(key) || '')
                .split(',').filter(Boolean).map(value => value.replace(/%2C|%25/gi, token => token.toLowerCase() === '%2c' ? ',' : '%')));
            this.selectedCategories = readSet('cat');
            this.selectedTags = readSet('tag');
            this.categoryMode = pageURL.searchParams.get('catMode')?.toLowerCase() === 'and' ? 'AND' : 'OR';
            this.tagMode = pageURL.searchParams.get('tagMode')?.toLowerCase() === 'or' ? 'OR' : 'AND';
            if (this.data) this.renderFilters(this.data);
            this.updateReset();
        }
        this.doSearch();
    }

    private updateQueryString() {
        const pageURL = new URL(window.location.toString());
        const setParam = (key: string, value: string) => {
            if (value) pageURL.searchParams.set(key, value);
            else pageURL.searchParams.delete(key);
        };
        pageURL.searchParams.delete('keyword');
        setParam('q', this.input.value.trim());
        if (this.filters) {
            const serialize = (values: Set<string>) => Array.from(values)
                .map(value => value.replace(/%/g, '%25').replace(/,/g, '%2C')).join(',');
            setParam('cat', serialize(this.selectedCategories));
            setParam('catMode', this.categoryMode === 'OR' ? '' : 'and');
            setParam('tag', serialize(this.selectedTags));
            setParam('tagMode', this.tagMode === 'AND' ? '' : 'or');
        }
        window.history.replaceState(window.history.state, '', pageURL.toString());
    }

    private static matchesTaxonomy(values: string[], selected: Set<string>, mode: 'AND' | 'OR') {
        if (!selected.size) return true;
        const matches = (value: string) => values.includes(value);
        return mode === 'AND' ? Array.from(selected).every(matches) : Array.from(selected).some(matches);
    }

    private bindFilters() {
        if (!this.filters) return;
        this.filters.addEventListener('click', event => {
            const button = (event.target as HTMLElement).closest('button');
            if (!button) return;
            if (button.classList.contains('search-filters__reset')) {
                this.input.value = '';
                this.selectedCategories.clear();
                this.selectedTags.clear();
                this.categoryMode = 'OR';
                this.tagMode = 'AND';
            } else {
                const group = button.closest<HTMLElement>('[data-taxonomy]');
                if (!group) return;
                const isCategory = group.dataset.taxonomy === 'categories';
                const selected = isCategory ? this.selectedCategories : this.selectedTags;
                if (button.dataset.mode === 'AND' || button.dataset.mode === 'OR') {
                    if (isCategory) this.categoryMode = button.dataset.mode;
                    else this.tagMode = button.dataset.mode;
                } else if (button.dataset.value !== undefined) {
                    if (selected.has(button.dataset.value)) selected.delete(button.dataset.value);
                    else selected.add(button.dataset.value);
                }
            }
            if (this.data) this.renderFilters(this.data);
            this.updateReset();
            this.updateQueryString();
            this.doSearch();
        });
    }

    private renderFilters(data: pageData[]) {
        if (!this.filters) return;
        for (const taxonomy of ['categories', 'tags'] as const) {
            const group = this.filters.querySelector<HTMLElement>(`[data-taxonomy="${taxonomy}"]`);
            if (!group) continue;
            const selected = taxonomy === 'categories' ? this.selectedCategories : this.selectedTags;
            const mode = taxonomy === 'categories' ? this.categoryMode : this.tagMode;
            group.querySelectorAll<HTMLButtonElement>('[data-mode]').forEach(button =>
                button.setAttribute('aria-pressed', String(button.dataset.mode === mode)));
            const chips = group.querySelector<HTMLElement>('.search-filters__chips');
            if (!chips) continue;
            const values = new Set<string>();
            data.forEach(item => item[taxonomy].forEach(value => values.add(value)));
            if (taxonomy === 'tags') group.hidden = values.size === 0;
            const focusedValue = document.activeElement instanceof HTMLButtonElement &&
                chips.contains(document.activeElement) ? document.activeElement.dataset.value : undefined;
            chips.replaceChildren();
            Array.from(values).sort((a, b) => a.localeCompare(b, 'it')).forEach(value => {
                const button = document.createElement('button');
                button.type = 'button';
                button.dataset.value = value;
                button.textContent = value;
                button.setAttribute('aria-pressed', String(selected.has(value)));
                if (taxonomy === 'categories') {
                    const color = this.categoryColors[value.toLocaleLowerCase('it')];
                    if (color) {
                        button.style.borderInlineStartColor = color;
                        button.classList.add('search-filters__category');
                    }
                }
                chips.append(button);
                if (value === focusedValue) button.focus({ preventScroll: true });
            });
        }
    }

    private updateReset() {
        const reset = this.filters?.querySelector<HTMLButtonElement>('.search-filters__reset');
        if (reset) reset.hidden = !this.input.value.trim() && !this.selectedCategories.size && !this.selectedTags.size;
    }

    private showError(error: unknown) {
        console.error('Impossibile caricare l’indice di ricerca:', error);
        const message = 'Impossibile caricare l’indice di ricerca. Ricarica la pagina e riprova.';
        const errorElement = this.filters?.querySelector<HTMLElement>('.search-filters__error');
        if (errorElement) {
            errorElement.textContent = message;
            errorElement.hidden = false;
        } else {
            this.resultTitle.textContent = message;
            this.container.classList.remove('hidden');
        }
    }

    public static render(item: pageData) {
        return (
            <article>
                <a href={item.permalink}>
                    <div class="article-details">
                        <h2 class="article-title" dangerouslySetInnerHTML={{ __html: item.title }}></h2>
                        <section class="article-preview" dangerouslySetInnerHTML={{ __html: item.preview }}></section>
                    </div>
                    {item.image &&
                        <div class="article-image">
                            <img src={item.image} loading="lazy" />
                        </div>
                    }
                </a>
            </article>
        );
    }
}

declare global {
    interface Window {
        searchResultTitleTemplate: string;
    }
}

function initializeSearch() {
    document.querySelectorAll<HTMLFormElement>('.search-form[data-json]').forEach(searchForm => {
        const result = searchForm.nextElementSibling;
        const searchInput = searchForm.querySelector<HTMLInputElement>('input');
        const searchResultList = result?.querySelector<HTMLDivElement>('.search-result--list');
        const searchResultTitle = result?.querySelector<HTMLHeadingElement>('.search-result--title');
        if (!searchInput || !searchResultList || !searchResultTitle || searchForm.dataset.searchInitialized) return;
        searchForm.dataset.searchInitialized = 'true';
        new Search({
            form: searchForm,
            input: searchInput,
            list: searchResultList,
            resultTitle: searchResultTitle,
            resultTitleTemplate: window.searchResultTitleTemplate
        });
    });
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeSearch);
} else {
    initializeSearch();
}

export default Search;
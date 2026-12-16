/*!
*   Hugo Theme Stack
*
*   @author: Jimmy Cai
*   @website: https://jimmycai.com
*   @link: https://github.com/CaiJimmy/hugo-theme-stack
*/
import menu from './menu';
import createElement from './createElement';
import StackColorScheme from './colorScheme';
import { setupScrollspy } from './scrollspy';
import { setupSmoothAnchors } from './smoothAnchors';
import { setupPaginationJump } from './pagination';
import { setupCodeCopy } from './code-copy';

let Stack = {
    init: () => {
        /**
         * Bind menu event
         */
        menu();

        const menuParams = new URLSearchParams(window.location.search);
        const expandMenuId = menuParams.get('expand');
        const expandableMenuItem = expandMenuId
            ? Array.from(document.querySelectorAll<HTMLElement>('#main-menu [data-menu-id]'))
                .find(item => item.dataset.menuId === expandMenuId)
            : undefined;
        const submenu = expandableMenuItem?.querySelector('details');
        if (submenu) {
            submenu.open = true;
        }

        if ((menuParams.get('menu') === 'open' || submenu) && window.matchMedia('(max-width: 767px)').matches) {
            document.body.classList.add('show-menu');
            document.getElementById('main-menu')?.classList.add('show');
            document.getElementById('toggle-menu')?.classList.add('is-active');
        }

        const articleContent = document.querySelector('.article-content') as HTMLElement;
        if (articleContent) {
            setupSmoothAnchors();
            setupScrollspy();
            setupCodeCopy();
        }

        setupPaginationJump();

        new StackColorScheme(document.getElementById('dark-mode-toggle')!);
    }
}

window.addEventListener('DOMContentLoaded', () => {
    setTimeout(function () {
        Stack.init();
    }, 0);
})

declare global {
    interface Window {
        createElement: any;
        Stack: any
    }
}

window.Stack = Stack;
window.createElement = createElement;

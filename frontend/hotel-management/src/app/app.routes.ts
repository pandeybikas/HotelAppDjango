import { Routes } from '@angular/router';

export const routes: Routes = [
     {
        path: 'cafe',

        loadComponent: () =>
            import('./pages/cafe/cafe')
                .then(m => m.Cafe)
    },
];

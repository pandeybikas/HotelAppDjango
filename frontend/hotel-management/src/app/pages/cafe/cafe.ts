import { Component, OnInit, inject, signal } from '@angular/core';
import { CafeService } from './services/cafe';
import { CafeModel } from './models/cafe.model';
import { environment } from '../../../environments/environment.development';

@Component({
  selector: 'app-cafe',
  imports: [],
  templateUrl: './cafe.html',
  styleUrl: './cafe.css',
})
export class Cafe implements OnInit {
  private cafeService = inject(CafeService);
  readonly cafes = signal<CafeModel[]>([]);
  readonly isLoading = signal(true);
  readonly errorMessage = signal('');
  private mediaBaseUrl = environment.apiUrl;

  ngOnInit(): void {
    this.loadCafes();
  }

  loadCafes(): void {
    this.isLoading.set(true);
    this.errorMessage.set('');
    this.cafeService.getCafes().subscribe({
      next: (response: CafeModel[]) => {
        this.cafes.set(response);
        this.isLoading.set(false);
      },
      error: (error) => {
        console.error('Unable to load cafes', error);
        this.errorMessage.set(
          'We could not load cafes. Please check your connection and try again.'
        );
        this.isLoading.set(false);
      },
    });
  }

  getCafeImageUrl(imagePath: string | null): string | null {
    if (!imagePath) return null;
    return new URL(imagePath, this.mediaBaseUrl).toString();
  }
}

import { Component, OnInit, inject } from '@angular/core';
import { CafeService } from './services/cafe';
import { CafeModel } from './models/cafe.model';
import { environment } from '../../../environments/environment.development';
import { CommonModule } from '@angular/common';
@Component({
  selector: 'app-cafe',
  imports: [CommonModule],
  templateUrl: './cafe.html',
  styleUrl: './cafe.css',
})
export class Cafe implements OnInit{
  private cafeService = inject(CafeService)
  cafes: CafeModel[] = []
  isLoading = true
  errorMessage:string=''
  private mediaBaseUrl = environment.apiUrl
  ngOnInit(): void {
    this.loadCafes()
  }

  loadCafes(): void {
    this.isLoading = true;
    this.errorMessage = '';
    this.cafeService.getCafes().subscribe({
      next: (response : CafeModel[])=>{
        this.cafes = response;
        this.isLoading = false;
        console.log("my response is ",response)
      },
      error: (error) => {
        console.error('Unable to load cafes', error);
        this.errorMessage = 'We could not load cafes. Please check your connection and try again.';
        this.isLoading = false;
      },
    })
  }

  getCafeImageUrl(imagePath: string | null): string | null {
    if (!imagePath) return null;
    return new URL(imagePath, this.mediaBaseUrl).toString();
  }
}

import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { CafeModel } from '../models/cafe.model';
import { environment } from '../../../../environments/environment.development';

@Injectable({
  providedIn: 'root',
})
export class CafeService {
  private http= inject(HttpClient);
  private baseUrl= environment.apiUrl;

  getCafes():Observable<CafeModel[]>{
    return this.http.get<CafeModel[]>(`${this.baseUrl}/api/cafes/`)
  }

}

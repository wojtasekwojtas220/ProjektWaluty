import { Component, OnInit } from '@angular/core';
import { HttpClient } from '@angular/common/http';

interface Rate {
  currency_code: string;
  rate: number;
  rate_date: string;
  year: number;
  quarter: number;
  month: number;
  day: number;
}

@Component({
  selector: 'app-root',
  standalone: false,  // <--- TO JEST KLUCZ DO NAPRAWY BŁĘDU
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent implements OnInit {
  rates: Rate[] = [];
  filteredRates: Rate[] = [];
  
  // Filtry
  selectedYear: string = '';
  selectedQuarter: string = '';
  
  constructor(private http: HttpClient) {}

  ngOnInit() {
    this.loadRates();
  }

  fetchFromNBP() {
    this.http.post('http://localhost:8000/currencies/fetch', {}).subscribe({
      next: (res: any) => {
        alert(res.message);
        this.loadRates();
      },
      error: (err) => alert('Błąd pobierania danych. Upewnij się, że backend działa.')
    });
  }

  loadRates() {
    this.http.get<Rate[]>('http://localhost:8000/currencies').subscribe(data => {
      this.rates = data;
      this.filterData();
    });
  }

  filterData() {
    this.filteredRates = this.rates.filter(r => {
      let matchesYear = true;
      let matchesQuarter = true;

      if (this.selectedYear) {
        matchesYear = r.year.toString() === this.selectedYear;
      }
      if (this.selectedQuarter) {
        matchesQuarter = r.quarter.toString() === this.selectedQuarter;
      }

      return matchesYear && matchesQuarter;
    });
  }
}
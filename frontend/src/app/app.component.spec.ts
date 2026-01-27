import { TestBed } from '@angular/core/testing';
import { HttpClientTestingModule } from '@angular/common/http/testing';
import { AppComponent } from './app.component';
import { FormsModule } from '@angular/forms';

describe('AppComponent', () => {
  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [
        HttpClientTestingModule,
        FormsModule
      ],
      declarations: [
        AppComponent
      ],
    }).compileComponents();
  });

  it('powinien utworzyć komponent', () => {
    const fixture = TestBed.createComponent(AppComponent);
    const app = fixture.componentInstance;
    expect(app).toBeTruthy();
  });

  it('powinien mieć pustą listę kursów na początku', () => {
    const fixture = TestBed.createComponent(AppComponent);
    const app = fixture.componentInstance;
    expect(app.rates.length).toEqual(0);
  });

  it('funkcja filterData powinna filtrować poprawnie', () => {
    const fixture = TestBed.createComponent(AppComponent);
    const app = fixture.componentInstance;
    
    // Mock danych
    app.rates = [
      { currency_code: 'USD', rate: 4.0, rate_date: '2024-01-01', year: 2024, quarter: 1, month: 1, day: 1 },
      { currency_code: 'EUR', rate: 4.5, rate_date: '2025-05-01', year: 2025, quarter: 2, month: 5, day: 1 }
    ];

    app.selectedYear = '2024';
    app.filterData();

    expect(app.filteredRates.length).toBe(1);
    expect(app.filteredRates[0].currency_code).toBe('USD');
  });
});
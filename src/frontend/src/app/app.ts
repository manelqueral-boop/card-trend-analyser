import { HttpClient } from '@angular/common/http';
import { Component, DestroyRef, computed, inject, signal } from '@angular/core';
import { takeUntilDestroyed } from '@angular/core/rxjs-interop';
import { Subject, catchError, distinctUntilChanged, finalize, map, of, switchMap, takeUntil, timer } from 'rxjs';

interface CardSuggestion {
  cardmarketID: number;
  label: string;
}

type CardPrices = Record<string, number | null>;

@Component({
  selector: 'app-root',
  styleUrl: './app.css',
  templateUrl: './app.html',
})
export class App {
  private readonly http = inject(HttpClient);
  private readonly destroyRef = inject(DestroyRef);
  private readonly searches = new Subject<string>();

  protected readonly input = signal('');
  protected readonly suggestions = signal<CardSuggestion[]>([]);
  protected readonly status = signal('');
  protected readonly selectedCardId = signal<number | null>(null);
  protected readonly prices = signal<CardPrices | null>(null);
  protected readonly priceDifference = computed(() => {
    const low = this.prices()?.['low'];
    const trend = this.prices()?.['trend'];
    if (low == null || trend == null) return null;

    return {
      percentage: low > 0 ? Number(((trend / low) * 100 - 100).toFixed(2)) : null,
      gain: Number((trend - low).toFixed(2)),
    };
  });
  protected readonly priceStatus = signal('');
  protected readonly loadingPrices = signal(false);
  protected readonly priceMetrics = [
    { key: 'avg', label: 'Average' },
    { key: 'low', label: 'Low' },
    { key: 'trend', label: 'Trend' },
    { key: 'avg1', label: '1-day average' },
    { key: 'avg7', label: '7-day average' },
    { key: 'avg30', label: '30-day average' },
  ];

  constructor() {
    this.searches
      .pipe(
        distinctUntilChanged(),
        switchMap((query) => {
          this.suggestions.set([]);
          this.status.set('');
          if (query.length < 2) return of(null);

          return timer(300).pipe(
            switchMap(() => this.http.get<CardSuggestion[]>('/cardNames', { params: { q: query } })),
            map((names) => ({ names, status: names.length ? '' : 'No matching cards.' })),
            catchError(() => of({ names: [], status: 'Could not load card suggestions.' })),
          );
        }),
        takeUntilDestroyed(),
      )
      .subscribe((result) => {
        if (result) {
          this.suggestions.set(result.names);
          this.status.set(result.status);
        }
      });
  }

  protected search(value: string): void {
    this.input.set(value);
    this.selectedCardId.set(null);
    this.prices.set(null);
    this.priceStatus.set('');
    this.searches.next(value.trim());
  }

  protected select(card: CardSuggestion): void {
    this.input.set(card.label);
    this.selectedCardId.set(card.cardmarketID);
    this.searches.next('');
  }

  protected searchPrices(): void {
    const cardmarketID = this.selectedCardId();
    if (cardmarketID === null || this.loadingPrices()) return;

    this.prices.set(null);
    this.priceStatus.set('Loading prices…');
    this.loadingPrices.set(true);
    this.http
      .get<CardPrices | null>('/cardPrices', { params: { cardmarketID } })
      .pipe(
        takeUntil(this.searches),
        takeUntilDestroyed(this.destroyRef),
        finalize(() => this.loadingPrices.set(false)),
      )
      .subscribe({
        next: (prices) => {
          this.prices.set(prices);
          this.priceStatus.set(prices ? '' : 'No prices available for this card.');
        },
        error: () => this.priceStatus.set('Could not load card prices.'),
      });
  }
}

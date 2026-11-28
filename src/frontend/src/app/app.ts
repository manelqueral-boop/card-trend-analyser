import { HttpClient } from '@angular/common/http';
import { Component, inject, signal } from '@angular/core';
import { finalize } from 'rxjs';

@Component({
  selector: 'app-root',
  styleUrl: './app.css',
  templateUrl: './app.html',
})
export class App {
  private readonly http = inject(HttpClient);

  protected readonly checking = signal(false);
  protected readonly message = signal('');

  protected testApi(): void {
    this.checking.set(true);
    this.message.set('Checking the API…');

    this.http
      .get('/healthCheck', { responseType: 'text' })
      .pipe(finalize(() => this.checking.set(false)))
      .subscribe({
        next: (message) => this.message.set(message),
        error: () => this.message.set('Could not reach the API.'),
      });
  }
}

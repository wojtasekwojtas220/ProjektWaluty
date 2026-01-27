import { NgModule } from '@angular/core';
import { BrowserModule } from '@angular/platform-browser';
import { HttpClientModule } from '@angular/common/http'; // WAŻNE
import { FormsModule } from '@angular/forms'; // WAŻNE

import { AppComponent } from './app.component';

@NgModule({
  declarations: [
    AppComponent
  ],
  imports: [
    BrowserModule,
    HttpClientModule, // Dodane
    FormsModule       // Dodane
  ],
  providers: [],
  bootstrap: [AppComponent]
})
export class AppModule { }
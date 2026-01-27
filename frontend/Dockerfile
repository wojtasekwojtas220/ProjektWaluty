# Używamy Node 20 (wymagany dla Angular 17+ i Vite)
FROM node:20-alpine

WORKDIR /app

# Instalujemy Angular CLI globalnie
RUN npm install -g @angular/cli

# Kopiujemy pliki zależności
COPY package.json package-lock.json ./

# Instalujemy zależności (czysta instalacja wewnątrz Linuxa)
RUN npm install

# Kopiujemy resztę kodu
COPY . .

# Uruchamiamy aplikację. 
# --host 0.0.0.0: udostępnia aplikację na zewnątrz kontenera
# --poll 2000: wymusza odświeżanie plików na Windowsie (ważne!)
# --disable-host-check: zapobiega błędom bezpieczeństwa przy tunelowaniu
CMD ["ng", "serve", "--host", "0.0.0.0", "--poll", "2000"]
// app2/assets/sw.js
const CACHE_NAME = 'reflex-pwa-cache-v1';
const urlsToCache = [
  '/',
  '/index.html',
  // PWA manifest
  '/manifest.json',
  // PWA icons (placeholders for now)
  '/icon-192x192.png',
  '/icon-512x512.png',
  // Add other critical assets here (CSS, JS bundles, etc.)
  // These paths need to be updated after a build to reflect actual asset names
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => {
        console.log('Opened cache');
        return cache.addAll(urlsToCache);
      })
  );
});

self.addEventListener('fetch', event => {
  event.respondWith(
    caches.match(event.request)
      .then(response => {
        // Cache hit - return response
        if (response) {
          return response;
        }
        return fetch(event.request);
      })
  );
});

// Activate event (optional, for cache cleanup)
self.addEventListener('activate', event => {
  const cacheWhitelist = [CACHE_NAME];
  event.waitUntil(
    caches.keys().then(cacheNames => {
      return Promise.all(
        cacheNames.map(cacheName => {
          if (cacheWhitelist.indexOf(cacheName) === -1) {
            return caches.delete(cacheName);
          }
        })
      );
    })
  );
});
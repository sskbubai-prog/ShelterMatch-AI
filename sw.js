const CACHE_NAME = "sheltermatch-v1";

const APP_SHELL = [

    "/",

    "/login.html",

    "/citizen.html",

    "/manager.html",

    "/control-room.html",

    "/manifest.json",

    "/static/css/style.css",

    "/static/js/api.js",

    "/static/js/app.js",

    "/static/js/i18n.js",

    "/static/js/map.js",

    "/static/js/citizen.js",

    "/static/js/manager.js",

    "/static/js/control-room.js"

];


self.addEventListener(
    "install",
    event => {

        event.waitUntil(

            caches.open(CACHE_NAME).then(
                cache => cache.addAll(APP_SHELL)
            )

        );

        self.skipWaiting();

    }
);


self.addEventListener(
    "activate",
    event => {

        event.waitUntil(

            caches.keys().then(
                keys => Promise.all(

                    keys.map(key => {

                        if (key !== CACHE_NAME) {

                            return caches.delete(key);

                        }

                    })

                )
            )

        );

        self.clients.claim();

    }
);


self.addEventListener(
    "fetch",
    event => {

        const request = event.request;

        if (request.method !== "GET") {
            return;
        }

        const url = new URL(request.url);

        if (url.origin !== self.location.origin) {
            return;
        }

        if (url.pathname.startsWith("/api/")) {

            return;

        }

        event.respondWith(

            fetch(request).then(response => {

                if (response.ok) {

                    const copy = response.clone();

                    caches.open(CACHE_NAME).then(
                        cache => cache.put(request, copy)
                    );

                }

                return response;

            }).catch(async () => {

                const cached = await caches.match(request);

                if (cached) return cached;

                if (request.mode === "navigate") {

                    return caches.match("/");

                }

                return new Response(
                    "Offline resource unavailable.",
                    {
                        status: 503,
                        headers: {
                            "Content-Type": "text/plain"
                        }
                    }
                );

            })

        );

    }
);
# Stage 1: Stage static assets cleanly
FROM alpine:3.20 AS assets

WORKDIR /site
COPY . /src
RUN cp /src/index.html /site/ \
    && find /src -maxdepth 1 -type f \( -name "*.jpeg" -o -name "*.jpg" -o -name "*.png" -o -name "*.webp" -o -name "*.pdf" \) -exec cp {} /site/ \;

# Stage 2: Minimal Nginx Alpine runtime image
FROM nginx:1.27-alpine

RUN rm -f /etc/nginx/conf.d/default.conf
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=assets /site/ /usr/share/nginx/html/

EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]

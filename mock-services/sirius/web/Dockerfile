FROM nginx:alpine3.24-slim@sha256:16e1ee2677b0d3bd86f318c5d92e53e77fd84ee60a51313f712b805367059865

RUN apk add --no-cache busybox=1.37.0-r35 ca-certificates-bundle=20261020-r0 libcrypto3=3.5.10-r0 libssl3=3.5.10-r0 ssl_client=1.37.0-r35 zlib=1.4-r0

COPY nginx.conf /etc/nginx/conf.d/default.conf

CMD ["nginx", "-g", "daemon off;"]

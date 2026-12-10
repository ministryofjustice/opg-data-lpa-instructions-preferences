FROM nginx:alpine3.24-slim@sha256:a97e53d8e908053968e414bc3ab19760710ece8bd5a509a93ba522ad22c6d81e

RUN apk add --no-cache ca-certificates-bundle=20261020-r0 libcrypto3=3.5.9-r1 libssl3=3.5.9-r1 zlib=1.3.2-r1

COPY nginx.conf /etc/nginx/conf.d/default.conf

CMD ["nginx", "-g", "daemon off;"]

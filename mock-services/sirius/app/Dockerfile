FROM node:26.15.0-alpine3.24@sha256:5ad993aa6dbdfde1ee44f2e9d3cfba127e9985815965d4269b7ade77b54a8392
COPY sirius.yml run.sh /app/
RUN apk add --no-cache busybox=1.37.0-r32 ca-certificates-bundle=20261020-r0 libcrypto3=3.5.10-r0 libssl3=3.5.10-r0 ssl_client=1.37.0-r32 zlib=1.4-r0

WORKDIR  /app

COPY ./package.json /app/package.json
COPY ./package-lock.json /app/package-lock.json

RUN npm ci --ignore-scripts

RUN npm uninstall -g npm

RUN apk add --no-cache zlib=1.4-r0

RUN chown -R node:node /app

USER node

RUN chmod +x run.sh
ENTRYPOINT ["/app/run.sh"]

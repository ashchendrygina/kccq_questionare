# Dockerfile to build frontend-admin (with vite) and frontend-telegram
# (with create-react-app) image

# Stage 1: Build frontend-admin
FROM node:latest AS build-frontend-admin


WORKDIR /app
COPY ./frontend-admin/package.json ./
COPY ./frontend-admin/package-lock.json ./
RUN npm ci

COPY ./frontend-admin/src ./src
COPY ./frontend-admin/public ./public
COPY ./frontend-admin/vite.config.ts ./
COPY ./frontend-admin/index.html ./

ARG REACT_APP_BASE_API_URL

ENV VITE_BASE_API_URL $REACT_APP_BASE_API_URL

RUN npm run build

# Stage 2: Build frontend-telegram
FROM node:latest AS build-frontend-telegram
WORKDIR /app
COPY ./frontend-telegram/package.json ./
COPY ./frontend-telegram/package-lock.json ./
RUN npm ci

COPY ./frontend-telegram/src ./src
COPY ./frontend-telegram/public ./public
COPY ./frontend-telegram/tsconfig.json ./
COPY ./frontend-telegram/tsconfig.node.json ./
COPY ./frontend-telegram/index.html ./
COPY ./frontend-telegram/vite.config.ts ./


ENV VITE_BASE_API_URL $REACT_APP_BASE_API_URL
RUN echo "VITE_BASE_API_URL=$REACT_APP_BASE_API_URL" > .env

RUN npm run build

# Stage 3: Build frointend-public
FROM node:latest AS build-frontend-public
WORKDIR /app
COPY ./kccq-calculator/package.json ./
COPY ./kccq-calculator/package-lock.json ./
RUN npm ci

COPY ./kccq-calculator/src ./src
COPY ./kccq-calculator/public ./public
COPY ./kccq-calculator/tsconfig.json ./
COPY ./kccq-calculator/tsconfig.node.json ./
COPY ./kccq-calculator/index.html ./
COPY ./kccq-calculator/vite.config.ts ./


ENV VITE_BASE_API_URL $REACT_APP_BASE_API_URL
RUN echo "VITE_BASE_API_URL=$REACT_APP_BASE_API_URL" > .env

RUN npm run build

# Stage 4: Build nginx image
FROM nginx:latest

COPY --from=build-frontend-admin /app/dist /usr/share/nginx/html
COPY --from=build-frontend-telegram /app/dist /usr/share/nginx/html/telegram
COPY --from=build-frontend-public /app/dist /usr/share/nginx/html/calculator

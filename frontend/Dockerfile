# ========== Build Stage ==========
FROM node:18-alpine AS build

WORKDIR /app

# 安装依赖
COPY package.json package-lock.json ./
RUN npm ci --legacy-peer-deps

# 复制源码
COPY . .

# 构建（跳过 vue-tsc 类型检查以加速构建）
RUN NODE_OPTIONS=--max_old_space_size=4096 npx vite build

# ========== Production Stage ==========
FROM nginx:1.25-alpine

# 复制构建产物到 nginx 静态目录
COPY --from=build /app/dist /usr/share/nginx/html

# 复制 nginx 配置
COPY nginx/default.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]

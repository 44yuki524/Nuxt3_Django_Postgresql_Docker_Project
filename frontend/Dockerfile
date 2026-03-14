FROM node:20-slim

WORKDIR /app

RUN apt-get update && apt-get install -y python3 make g++ && rm -rf /var/lib/apt/lists/*

ENV HOST 0.0.0.0
EXPOSE 3000

CMD ["sh", "-c", "npm install && npm run dev"]

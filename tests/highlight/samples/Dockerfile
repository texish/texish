# where it runs
FROM debian:12 AS build
WORKDIR /shop
COPY . .
RUN apt-get update && echo "ready"
EXPOSE 8080
CMD ["./shop", "--open"]

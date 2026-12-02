# methods/golang/build.sh
#!/bin/bash

echo "Building Golang attack methods..."

# Build UDP Flood
cd methods/golang
go build -o udp_flood udp_flood.go

# Build TCP SYN Flood
go build -o tcp_syn tcp_syn.go

# Build HTTP Flood
go build -o http_flood http_flood.go

echo "Build complete!"
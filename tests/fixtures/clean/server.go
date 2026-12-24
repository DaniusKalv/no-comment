// Copyright 2026 Example Authors. All rights reserved.

//go:build linux

package server

import "fmt"

//go:generate stringer -type=State

var banner = `raw string with // slashes
and /* stars */ and a "quote`

var quote = '"'
var slash = '/'

func Serve() { //nolint:gocyclo // routing table
	fmt.Println(banner, quote, slash, "http://localhost")
}

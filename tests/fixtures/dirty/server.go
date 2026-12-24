package server

import "fmt"

// FLAG Serve starts the server.
func Serve() {
	banner := `raw // string` // FLAG after a raw string
	quote := '\'' // FLAG after an escaped quote
	/* FLAG block */
	fmt.Println(banner, quote)
}

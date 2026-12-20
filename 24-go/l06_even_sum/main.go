package main

import "fmt"

func main() {
    n := 10
    total := 0

    for i := 1; i <= n; i++ {
        if i%2 == 0 {
            fmt.Println(i)
            total += i
        }
    }

    fmt.Println(total)
}

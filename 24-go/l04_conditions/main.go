package main

import "fmt"

func main() {
    x := 0

    if x > 0 {
        fmt.Println("Positive")
    } else if x == 0 {
        fmt.Println("Zero")
    } else {
        fmt.Println("Negative")
    }

    age := 20
    member := false

    if age >= 18 && !member {
        fmt.Println("Adult guest")
    }

    if age < 13 || member {
        fmt.Println("Discount")
    } else {
        fmt.Println("Full price")
    }
}

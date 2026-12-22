let x = 0

if x > 0 {
    print("Positive")
} else if x == 0 {
    print("Zero")
} else {
    print("Negative")
}

let age = 20
let member = false

if age >= 18 && !member {
    print("Adult guest")
}

if age < 13 || member {
    print("Discount")
} else {
    print("Full price")
}

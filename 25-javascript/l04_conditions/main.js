let x = 0;

if (x > 0) {
    console.log("Positive");
} else if (x === 0) {
    console.log("Zero");
} else {
    console.log("Negative");
}

let age = 20;
let member = false;

if (age >= 18 && !member) {
    console.log("Adult guest");
}

if (age < 13 || member) {
    console.log("Discount");
} else {
    console.log("Full price");
}

fn main() {
    let x = -5;

    if x > 0 {
        println!("Positive");
    } else if x == 0 {
        println!("Zero");
    } else {
        println!("Negative");
    }

    let age = 20;
    let member = false;

    if age >= 18 && !member {
        println!("Adult guest");
    }

    if age < 13 || member {
        println!("Discount");
    } else {
        println!("Full price");
    }
}

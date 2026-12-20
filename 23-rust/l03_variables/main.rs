fn main() {
    let mut x: i32 = 20;
    x += 5;

    let pi: f64 = 3.14;
    let text: &str = "ABC";
    let active: bool = true;
    const MAX: i32 = 100;

    println!("Result: {}", x);
    println!("{}", pi);
    println!("{}", text);
    println!("{}", active);
    println!("{}", MAX);
    println!("{}", 5 / 2);
}

fn main() {
    let n = 10;
    let mut total = 0;

    for i in 1..=n {
        if i % 2 == 0 {
            println!("{}", i);
            total += i;
        }
    }

    println!("{}", total);
}

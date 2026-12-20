fn main() {
    for i in 0..3 {
        println!("{}", i);
    }

    println!("--");

    let mut i = 0;
    while i < 10 {
        i += 1;
        if i % 2 == 0 {
            continue;
        }
        if i > 7 {
            break;
        }
        println!("{}", i);
    }
}

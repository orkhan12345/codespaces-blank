for (let i = 0; i < 3; i++) {
    console.log(i);
}

console.log("--");

let i = 0;
while (i < 10) {
    i++;
    if (i % 2 === 0) {
        continue;
    }
    if (i > 7) {
        break;
    }
    console.log(i);
}

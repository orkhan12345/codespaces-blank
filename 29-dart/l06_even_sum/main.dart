void main() {
  const n = 10;
  var total = 0;

  for (var i = 1; i <= n; i++) {
    if (i % 2 == 0) {
      print(i);
      total += i;
    }
  }

  print(total);
}

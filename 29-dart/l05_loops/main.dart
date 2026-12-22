void main() {
  for (var i = 0; i < 3; i++) {
    print(i);
  }

  print('--');

  var i = 0;
  while (i < 10) {
    i++;
    if (i % 2 == 0) {
      continue;
    }
    if (i > 7) {
      break;
    }
    print(i);
  }
}

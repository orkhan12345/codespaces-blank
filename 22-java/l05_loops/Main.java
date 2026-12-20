public class Main {
    public static void main(String[] args) {
        for (int i = 0; i < 3; i++) {
            System.out.println(i);
        }

        System.out.println("--");

        int i = 0;
        while (i < 10) {
            i++;

            if (i % 2 == 0) {
                continue;
            }

            if (i > 7) {
                break;
            }

            System.out.println(i);
        }
    }
}
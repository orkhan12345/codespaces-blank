cat > 22-java/l06_even_sum/Main.java <<'EOF'
public class Main {
    public static void main(String[] args) {
        int n = 10;
        int total = 0;

        for (int i = 1; i <= n; i++) {
            if (i % 2 == 0) {
                System.out.println(i);
                total += i;
            }
        }

        System.out.println(total);
    }
}
EOF
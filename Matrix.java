import java.util.Random;

public class Matrix {
    public static void main(String[] args) {
        int n = 1024;
        if (args.length > 0) {
            n = Integer.parseInt(args[0]);
        }

        double[][] a = new double[n][n];
        double[][] b = new double[n][n];
        double[][] c = new double[n][n];

        Random rand = new Random();
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                a[i][j] = rand.nextDouble();
                b[i][j] = rand.nextDouble();
            }
        }

        long start = System.nanoTime();

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                for (int k = 0; k < n; k++) {
                    c[i][j] += a[i][k] * b[k][j];
                }
            }
        }

        long end = System.nanoTime();
        double elapsed = (end - start) / 1e9;
        System.out.printf("Java, Size=%d, Time=%.6f%n", n, elapsed);
    }
}

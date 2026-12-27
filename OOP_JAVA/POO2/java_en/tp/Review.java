//! montre=results.txt
import java.io.*;                                         // all of java.io
import java.util.Arrays;                                  // to sort

public class Review {                                     // the program
    public static void main(String[] args) {              // start
        String[] csv = new File(".").list((d, name) -> name.endsWith(".csv"));  // the filter
        Arrays.sort(csv);                                 // alphabetical order
        System.out.println("Files: " + Arrays.toString(csv));  // the list
        int sum = 0;                                      // total of the ratings
        int count = 0;                                    // how many ratings
        try (BufferedReader in = new BufferedReader(new FileReader("reviews.csv"));  // I read
             // I write
             PrintWriter out = new PrintWriter(new FileWriter("results.txt"))) {
            String line = in.readLine();                  // first line
            while (line != null) {                        // until the end
                String[] m = line.split(";");             // cuts at the semicolon
                try {                                     // a small net
                    int rating = Integer.parseInt(m[1]);  // can break
                    // aligned
                    out.printf("%-8s %d %s%n", m[0], rating, rating >= 3 ? "good" : "weak");
                    sum = sum + rating;                   // I add
                    count++;                              // one more
                } catch (NumberFormatException e) {       // "missing"
                    out.printf("%-8s - %s%n", m[0], m[1]);  // we note it anyway
                }                                         // end of catch
                line = in.readLine();                     // next line
            }                                             // end of while
            // (double): keeps the decimals
            out.printf("Average: %.2f%n", (double) sum / count);
        } catch (IOException e) {                         // missing file
            System.out.println("Error: " + e.getMessage());  // I explain
        }                                                 // end of catch
        System.out.println(count + " reviews read");      // the summary
    }                                                     // end of main
}                                                         // end of class Review

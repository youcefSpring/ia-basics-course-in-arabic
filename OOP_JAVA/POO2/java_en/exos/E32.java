//! montre=numbered.txt
import java.io.*;                              // all of java.io

public class E32 {                             // copy with line numbers
    public static void main(String[] args) {   // start
        try (BufferedReader in = new BufferedReader(new FileReader("prices.txt"));  // I read
             PrintWriter out = new PrintWriter(new FileWriter("numbered.txt"))) {  // I write
            int n = 1;                         // number of the line
            String line = in.readLine();       // first line
            while (line != null) {             // until the end
                out.println(n + ". " + line);  // the number in front
                n++;                           // next number
                line = in.readLine();          // next line
            }                                  // end of while
            System.out.println((n - 1) + " lines copied");  // the summary
        } catch (IOException e) {              // a file problem
            System.out.println("Error: " + e.getMessage());  // I explain
        }                                      // end of catch
    }                                          // end of main
}                                              // end of class E32

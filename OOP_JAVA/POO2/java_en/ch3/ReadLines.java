import java.io.BufferedReader;                         // reads line by line
import java.io.FileReader;                             // opens the text file
import java.io.IOException;                            // the possible error

public class ReadLines {                               // the program
    public static void main(String[] args) {           // start
        int total = 0;                                 // the sum of the prices
        try (BufferedReader f = new BufferedReader(new FileReader("prices.txt"))) {  // I open
            String line = f.readLine();                // first line
            while (line != null) {                     // null: the end of the file
                String[] parts = line.split(";");      // "Mouse;1200" -> "Mouse" and "1200"
                total = total + Integer.parseInt(parts[1]);  // I add the price
                System.out.println(parts[0] + " -> " + total);  // I show the sum
                line = f.readLine();                   // next line
            }                                          // end of while
        } catch (IOException e) {                      // missing file...
            System.out.println("Reading impossible");  // I explain
        }                                              // end of catch
    }                                                  // end of main
}                                                      // end of class ReadLines

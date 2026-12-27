import java.io.*;                                      // all of java.io

public class E33 {                                     // add up in spite of the wrong lines
    public static void main(String[] args) {           // start
        int total = 0;                                 // the sum
        // I open
        try (BufferedReader f = new BufferedReader(new FileReader("wrong_prices.txt"))) {
            String line = f.readLine();                // first line
            while (line != null) {                     // until the end
                try {                                  // a small net for ONE line
                    total = total + Integer.parseInt(line.split(";")[1]);  // can break
                // wrong line
                } catch (NumberFormatException | ArrayIndexOutOfBoundsException e) {
                    System.out.println("Line ignored: " + line);  // I explain
                }                                      // end of catch
                line = f.readLine();                   // I continue anyway
            }                                          // end of while
        } catch (IOException e) {                      // the big net: the file
            System.out.println("Reading impossible");  // I explain
        }                                              // end of catch
        System.out.println("Total: " + total);         // 1200 + 500
    }                                                  // end of main
}                                                      // end of class E33

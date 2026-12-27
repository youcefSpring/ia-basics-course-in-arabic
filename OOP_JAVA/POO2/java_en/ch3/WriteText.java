//! montre=orders.txt
import java.io.FileWriter;                             // writes characters into a file
import java.io.IOException;                            // the possible error
import java.io.PrintWriter;                            // adds println and printf

public class WriteText {                               // the program
    public static void main(String[] args) {           // start
        try (PrintWriter f = new PrintWriter(new FileWriter("orders.txt"))) {  // I open
            f.println("Amine;Headset");                // a line, as on the screen
            f.println("Bilal;Mouse");                  // another one
        } catch (IOException e) {                      // disk full, folder missing...
            System.out.println("Writing impossible");  // I explain
        // end of catch; the file is already closed
        }                                              // end of catch
        // true: after the rest
        try (PrintWriter f = new PrintWriter(new FileWriter("orders.txt", true))) {
            f.println("Karim;Cable");                  // added at the end
        } catch (IOException e) {                      // same possible problem
            System.out.println("Writing impossible");  // I explain
        }                                              // end of catch
        System.out.println("Done");                    // last message
    }                                                  // end of main
}                                                      // end of class WriteText

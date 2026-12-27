import java.io.FileReader;                             // reads characters
import java.io.IOException;                            // the possible error

public class ReadCharacters {                          // the program
    public static void main(String[] args) {           // start
        int letters = 0, lines = 0;                    // two counters
        try (FileReader f = new FileReader("prices.txt")) {  // I open
            // first character, as a number
            int c = f.read();
            while (c != -1) {                          // -1: the end of the file
                letters++;                             // one more character
                if (c == '\n') {                       // end of line?
                    lines++;                           // one more line
                }                                      // end of if
                c = f.read();                          // next character
            }                                          // end of while
        } catch (IOException e) {                      // missing file...
            System.out.println("Reading impossible");  // I explain
        }                                              // end of catch
        System.out.println(letters + " characters, " + lines + " lines");  // the result
    }                                                  // end of main
}                                                      // end of class ReadCharacters

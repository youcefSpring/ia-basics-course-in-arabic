//! nocompile
import java.io.FileReader;                            // to read a file

public class ForgottenChecked {                       // this program is wrong on purpose
    public static void main(String[] args) {          // start
        FileReader f = new FileReader("prices.txt");  // the file may be missing!
    }                                                 // end of main
}                                                     // end of class ForgottenChecked

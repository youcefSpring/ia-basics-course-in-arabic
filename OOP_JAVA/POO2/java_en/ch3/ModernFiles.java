import java.io.IOException;                            // disk problem
import java.nio.file.*;                                // Path, Files, StandardOpenOption

public class ModernFiles {                             // the program
    public static void main(String[] args) throws IOException {  // I warn
        Path f = Path.of("reviews.txt");               // the path
        Files.writeString(f, "Bag;5\n");               // creates or replaces the file
        Files.writeString(f, "Headset;4\n", StandardOpenOption.APPEND);  // adds at the end
        System.out.print(Files.readString(f));         // all the text, at once
        for (String line : Files.readAllLines(f)) {    // line by line
            System.out.println(line.split(";")[0]);    // the first column
        }                                              // end of for
        System.out.println(Files.size(f) + " bytes");  // the size
        Files.delete(f);                               // deletes
        System.out.println(Files.exists(f));           // it no longer exists
    }                                                  // end of main
}                                                      // end of class ModernFiles

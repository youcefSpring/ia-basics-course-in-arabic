import java.io.File;                                      // the class File
import java.io.FilenameFilter;                            // the contract "keep this name?"
import java.util.Arrays;                                  // to sort and to show

public class NameFilter {                                 // the program
    public static void main(String[] args) {              // start
        File folder = new File("photos");                 // the folder to look at
        FilenameFilter images = new FilenameFilter() {    // an anonymous class
            @Override                                     // I replace the inherited method
            public boolean accept(File d, String name) {  // called for EACH name
                return name.endsWith(".jpg");             // true: I keep it
            }                                             // end of accept
        };                                                // end of the anonymous class
        String[] a = folder.list(images);                 // only the images
        Arrays.sort(a);                                   // in order
        System.out.println(Arrays.toString(a));           // I display
        // the same job, as a lambda
        String[] b = folder.list((d, name) -> name.endsWith(".txt"));
        System.out.println(Arrays.toString(b));           // I display
    }                                                     // end of main
}                                                         // end of class NameFilter

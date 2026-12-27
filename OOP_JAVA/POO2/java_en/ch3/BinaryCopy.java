import java.io.File;                                   // for the size
import java.io.FileInputStream;                        // reads bytes
import java.io.FileOutputStream;                       // writes bytes
import java.io.IOException;                            // the possible error

public class BinaryCopy {                              // copies an image, a sound, a PDF...
    public static void main(String[] args) {           // start
        try (FileInputStream in = new FileInputStream("photos/bag.jpg");  // the source
             FileOutputStream out = new FileOutputStream("copy.jpg")) {  // the copy
            byte[] bucket = new byte[4096];            // a bucket of 4096 bytes
            int n = in.read(bucket);                   // fills the bucket; n = bytes read
            while (n != -1) {                          // -1: the end
                out.write(bucket, 0, n);               // empties only the n bytes read
                n = in.read(bucket);                   // next bucket
            }                                          // end of while
        } catch (IOException e) {                      // missing file...
            System.out.println("Copy impossible");     // I explain
        }                                              // end of catch
        File a = new File("photos/bag.jpg"), b = new File("copy.jpg");  // the two files
        System.out.println(a.length() == b.length());  // same size?
    }                                                  // end of main
}                                                      // end of class BinaryCopy

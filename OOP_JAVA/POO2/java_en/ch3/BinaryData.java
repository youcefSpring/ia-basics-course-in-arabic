import java.io.*;                                // all of java.io: shorter here

public class BinaryData {                        // keep numbers without writing them as text
    public static void main(String[] args) throws IOException {  // I warn
        // write
        try (DataOutputStream f = new DataOutputStream(new FileOutputStream("stock.dat"))) {
            f.writeUTF("Mouse");                 // a text
            f.writeInt(1200);                    // an integer: always 4 bytes
            f.writeDouble(4.5);                  // a real number: always 8 bytes
        }                                        // end of try
        // read again
        try (DataInputStream f = new DataInputStream(new FileInputStream("stock.dat"))) {
            System.out.println(f.readUTF());     // in the SAME order
            System.out.println(f.readInt());     // then the integer
            System.out.println(f.readDouble());  // then the real number
        }                                        // end of try
        System.out.println(new File("stock.dat").length() + " bytes");  // 2 + 5 + 4 + 8
    }                                            // end of main
}                                                // end of class BinaryData

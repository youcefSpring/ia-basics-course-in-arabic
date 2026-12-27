import java.io.*;                                // tout java.io : plus court ici

public class DonneesBinaires {                   // garder des nombres sans les écrire en texte
    public static void main(String[] args) throws IOException {  // je préviens
        // écrire
        try (DataOutputStream f = new DataOutputStream(new FileOutputStream("stock.dat"))) {
            f.writeUTF("Souris");                // un texte
            f.writeInt(1200);                    // un entier : toujours 4 octets
            f.writeDouble(4.5);                  // un réel : toujours 8 octets
        }                                        // fin du try
        // relire
        try (DataInputStream f = new DataInputStream(new FileInputStream("stock.dat"))) {
            System.out.println(f.readUTF());     // dans le MÊME ordre
            System.out.println(f.readInt());     // puis l'entier
            System.out.println(f.readDouble());  // puis le réel
        }                                        // fin du try
        System.out.println(new File("stock.dat").length() + " octets");  // 2 + 6 + 4 + 8
    }                                            // fin de main
}                                                // fin de la classe DonneesBinaires

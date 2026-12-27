import java.io.*;                              // all of java.io

public class ObjectsFile {                     // keep a model already trained
    // two risks
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        // write
        // the stream
        try (ObjectOutputStream f = new ObjectOutputStream(new FileOutputStream("m.dat"))) {
            f.writeObject(new Model(3.5, 8));  // the whole object, in one go
        }                                      // end of try
        // read again, tomorrow or on another PC
        // the stream
        try (ObjectInputStream f = new ObjectInputStream(new FileInputStream("m.dat"))) {
            Model m = (Model) f.readObject();  // I tell Java that it is a Model
            System.out.println("Week 4: " + m.predict(4) + " sales");  // 8 + 3.5 x 4
        }                                      // end of try
    }                                          // end of main
}                                              // end of class ObjectsFile

// empty contract: "you can store me in a file"
class Model implements Serializable {          // a line: sales = base + slope x week
    private final double slope;                // stored
    private final double base;                 // stored

    Model(double slope, double base) {         // constructor
        this.slope = slope;                    // fills the slope
        this.base = base;                      // fills the base
    }                                          // end of Model

    double predict(int week) {                 // the forecast
        return base + slope * week;            // the formula
    }                                          // end of predict
}                                              // end of class Model

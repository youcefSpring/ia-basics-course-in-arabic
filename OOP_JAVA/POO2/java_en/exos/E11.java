public class E11 {                            // the program
    public static void main(String[] args) {  // start
        int[] sales = { 1200, 3000, 500 };    // the data
        Statistic[] list = { new Average(), new Maximum() };  // two calculations
        for (Statistic s : list) {            // each calculation
            s.display(sales);                 // the parent's method
        }                                     // end of for
    }                                         // end of main
}                                             // end of class E11

abstract class Statistic {                    // "a statistic" alone does not exist
    private final String name;                // its name

    Statistic(String name) {                  // constructor
        this.name = name;                     // fills the name
    }                                         // end of Statistic

    abstract double compute(int[] t);         // each child computes

    void display(int[] t) {                   // shared by all
        System.out.printf("%s: %.2f%n", name, compute(t));  // 2 digits after the point
    }                                         // end of display
}                                             // end of class Statistic

class Average extends Statistic {             // first child
    Average() {                               // constructor
        super("Average");                     // the name, for the parent
    }                                         // end of Average

    @Override                                 // I replace the inherited method
    double compute(int[] t) {                 // its formula
        double sum = 0;                       // at the start
        for (int v : t) {                     // each sale
            sum = sum + v;                    // I add
        }                                     // end of for
        return sum / t.length;                // sum / count
    }                                         // end of compute
}                                             // end of class Average

class Maximum extends Statistic {             // second child
    Maximum() {                               // constructor
        super("Maximum");                     // the name, for the parent
    }                                         // end of Maximum

    @Override                                 // I replace the inherited method
    double compute(int[] t) {                 // its formula
        int max = t[0];                       // I think it is the first one
        for (int v : t) {                     // each sale
            max = Math.max(max, v);           // I keep the biggest
        }                                     // end of for
        return max;                           // the biggest
    }                                         // end of compute
}                                             // end of class Maximum

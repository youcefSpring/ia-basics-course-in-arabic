public class Forecast {                                   // predict the sales of week 4
    public static void main(String[] args) {              // start
        int[] weeks = { 1, 2, 3 };                        // x: the week number
        int[] sales = { 12, 14, 19 };                     // y: the sales of this week
        // two models, one contract
        Model[] models = { new AverageModel(), new LineModel() };
        for (Model m : models) {                          // each one
            m.train(weeks, sales);                        // it learns
            // it predicts
            System.out.println(m.getClass().getSimpleName() + ": " + m.predict(4));
        }                                                 // end of for
    }                                                     // end of main
}                                                         // end of class Forecast

interface Model {                                         // the contract of any model
    void train(int[] x, int[] y);                         // learn with the data

    double predict(int x);                                // predict a value

    static double average(int[] t) {                      // a shared tool
        double sum = 0;                                   // at the start
        for (int v : t) {                                 // each value
            sum = sum + v;                                // I add
        }                                                 // end of for
        return sum / t.length;                            // sum / count
    }                                                     // end of average
}                                                         // end of interface Model

class AverageModel implements Model {                     // the simplest model
    private double average;                               // what it remembers

    @Override                                             // I replace the inherited method
    public void train(int[] x, int[] y) {                 // promise 1
        average = Model.average(y);                       // the average of the sales
    }                                                     // end of train

    @Override                                             // I replace the inherited method
    public double predict(int x) {                        // promise 2
        return average;                                   // always the same answer
    }                                                     // end of predict
}                                                         // end of class AverageModel

class LineModel implements Model {                        // a line: y = base + slope * x
    private double slope;                                 // extra sales per week
    private double base;                                  // the start of the line

    @Override                                             // I replace the inherited method
    public void train(int[] x, int[] y) {                 // promise 1
        double mx = Model.average(x);                     // average of the weeks
        double my = Model.average(y);                     // average of the sales
        double top = 0;                                   // the top of the fraction
        double bottom = 0;                                // the bottom of the fraction
        for (int i = 0; i < x.length; i++) {              // each week
            top = top + (x[i] - mx) * (y[i] - my);        // gap of x times gap of y
            bottom = bottom + (x[i] - mx) * (x[i] - mx);  // gap of x, squared
        }                                                 // end of for
        slope = top / bottom;                             // the slope
        base = my - slope * mx;                           // the base
    }                                                     // end of train

    @Override                                             // I replace the inherited method
    public double predict(int x) {                        // promise 2
        return base + slope * x;                          // the formula of the line
    }                                                     // end of predict
}                                                         // end of class LineModel

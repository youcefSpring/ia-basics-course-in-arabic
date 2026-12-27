public class E13 {                                // the program
    public static void main(String[] args) {      // start
        int[] sales = { 12, 14, 19 };             // three weeks
        Model[] models = { new FixedModel(), new AverageModel() };  // two models
        for (Model m : models) {                  // each one
            if (m instanceof Trainable e) {       // can it ALSO learn?
                e.train(sales);                   // then I give it the data
            }                                     // end of if
            System.out.println("Forecast: " + m.predict());  // the shared contract
        }                                         // end of for
    }                                             // end of main
}                                                 // end of class E13

interface Model {                                 // first contract
    double predict();                             // give a forecast
}                                                 // end of interface Model

interface Trainable {                             // second contract
    void train(int[] data);                       // learn with data
}                                                 // end of interface Trainable

class FixedModel implements Model {               // only one contract
    @Override                                     // I replace the inherited method
    public double predict() {                     // kept
        return 10;                                // always 10, without thinking
    }                                             // end of predict
}                                                 // end of class FixedModel

class AverageModel implements Model, Trainable {  // two contracts
    private double average = 0;                   // what it has learned

    @Override                                     // I replace the inherited method
    public void train(int[] data) {               // contract 2
        double sum = 0;                           // at the start
        for (int d : data) {                      // each week
            sum = sum + d;                        // I add
        }                                         // end of for
        average = sum / data.length;              // it remembers the average
    }                                             // end of train

    @Override                                     // I replace the inherited method
    public double predict() {                     // contract 1
        return average;                           // it answers what it learned
    }                                             // end of predict
}                                                 // end of class AverageModel

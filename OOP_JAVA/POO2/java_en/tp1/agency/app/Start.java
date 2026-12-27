package agency.app;                           // the start-up folder

import agency.model.Parcel;                   // comes from model
import agency.service.Rate;                   // comes from service

public class Start {                          // the class to run
    public static void main(String[] args) {  // start
        Parcel c = new Parcel("Setif", 3);    // a parcel of 3 kg
        int price = new Rate().price(c);      // 400 + 50 x 3
        System.out.println(c.getCity() + ": " + price + " DA");  // the result
    }                                         // end of main
}                                             // end of class Start

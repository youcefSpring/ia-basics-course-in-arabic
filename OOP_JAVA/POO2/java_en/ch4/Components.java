//! capture=texte:0:Amine,choix:1
import java.awt.FlowLayout;                       // layout in a row
import javax.swing.*;                             // the components

public class Components extends JFrame {          // a window
    Components() {                                // I prepare it
        super("Components");                      // the title
        setLayout(new FlowLayout());              // the components, one after the other
        add(new JLabel("Name:"));                 // fixed text
        add(new JTextField(10));                  // a line to fill, 10 columns
        add(new JComboBox<>(new String[] { "Alger", "Oran", "Batna" }));  // list of choices
        add(new JCheckBox("Gift", true));         // check box, checked
        JRadioButton home = new JRadioButton("Home", true);  // choice 1, active
        JRadioButton pickup = new JRadioButton("Pickup point");  // choice 2
        ButtonGroup group = new ButtonGroup();    // only one choice at a time
        group.add(home);                          // in the group
        group.add(pickup);                        // in the group
        add(home);                                // in the window
        add(pickup);                              // in the window
        add(new JButton("Order"));                // a button
        // text area, with a scroll bar
        add(new JScrollPane(new JTextArea("A note...", 3, 22)));
        setSize(430, 190);                        // the size
        setDefaultCloseOperation(EXIT_ON_CLOSE);  // the cross stops everything
    }                                             // end of Components

    public static void main(String[] args) {      // start
        SwingUtilities.invokeLater(() -> new Components().setVisible(true));  // I display
    }                                             // end of main
}                                                 // end of class Components

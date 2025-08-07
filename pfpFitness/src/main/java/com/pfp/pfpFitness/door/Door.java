package com.pfp.pfpFitness.door;

import jakarta.persistence.*;

import java.time.LocalDate;
import java.time.LocalTime;
@Entity
@Table
public class Door {
    @Id
    @SequenceGenerator(
            name="door_sequence",
            sequenceName = "door_sequence",
            allocationSize = 1
    )
    @GeneratedValue(
            strategy = GenerationType.SEQUENCE,
            generator = "door_sequence"
    )

    private String IP_address;
    private String current_status;
    private LocalDate date_modified;
    private LocalTime time_modified;

    public Door() {
    }

    public Door(String IP_address, String current_status, LocalDate date_modified, LocalTime time_modified) {
        this.IP_address = IP_address;
        this.current_status = current_status;
        this.date_modified = date_modified;
        this.time_modified = time_modified;
    }

    public String getIP_address() {
        return IP_address;
    }

    public void setIP_address(String IP_address) {
        this.IP_address = IP_address;
    }

    public String getCurrent_status() {
        return current_status;
    }

    public void setCurrent_status(String current_status) {
        this.current_status = current_status;
    }

    public LocalDate getDate_modified() {
        return date_modified;
    }

    public void setDate_modified(LocalDate date_modified) {
        this.date_modified = date_modified;
    }

    public LocalTime getTime_modified() {
        return time_modified;
    }

    public void setTime_modified(LocalTime time_modified) {
        this.time_modified = time_modified;
    }
    
    @Override
    public String toString() {
        return "door{" +
                "IP_address='" + IP_address + '\'' +
                ", current_status='" + current_status + '\'' +
                ", date_modified=" + date_modified +
                ", time_modified=" + time_modified +
                '}';
    }
}

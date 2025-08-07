package com.pfp.pfpFitness.door;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@RestController
@CrossOrigin
@RequestMapping(path="door1")
public class DoorController {

    private final DoorService door_service;

    @Autowired
    public DoorController(DoorService doorService) {
        this.door_service = doorService;
    }

    @GetMapping()
    public void List<Door> get
}

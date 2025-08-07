package com.pfp.pfpFitness.door;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class DoorService {

    private final DoorRepository doorRepository;

    @Autowired
    public DoorService(DoorRepository doorRepository) {
        this.doorRepository = doorRepository;
    }

    public List<Door> getDataDoor(){
        return doorRepository.findAll();
    }
}

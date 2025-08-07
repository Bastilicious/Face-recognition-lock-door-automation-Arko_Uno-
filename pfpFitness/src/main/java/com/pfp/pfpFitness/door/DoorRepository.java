package com.pfp.pfpFitness.door;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface DoorRepository
        extends JpaRepository<Door, String> {
    @Query("SELECT s FROM Door s WHERE s.IP_address = ?1")
    Optional<Door> findDoorByIP_address(String IP_address);

}

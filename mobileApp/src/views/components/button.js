import Icon from 'react-native-vector-icons/MaterialIcons';
import React, { useState } from 'react';
import { 
    StyleSheet, 
    Text,
    TouchableOpacity,
 } from "react-native";




const Button = ({title, onPress = () => {}}) =>{

    return(
        <TouchableOpacity style={style.button} onPress={onPress} activeOpacity={0.7}>
            <Text style={style.btnTitle}>{title}</Text>
        </TouchableOpacity>
    );  
};


const style = StyleSheet.create({
    button:{
        width: 295,
        height: 55,
        backgroundColor: "#0B60B0",
        justifyContent: "center",
        alignItems: "center",
        borderRadius: 10,
    },
    btnTitle:{
        color: "white",
        fontSize: 18,
        fontFamily: "CeraPro-Bold",
    }
});

export default Button;
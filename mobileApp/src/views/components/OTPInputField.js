import Icon from 'react-native-vector-icons/MaterialIcons';
import { OtpInput } from "react-native-otp-entry";
import React, { useState } from 'react';
import { 
    StyleSheet, 
    View, 
    Text,
    TextInput } from "react-native";





const OTPInputField = ({error, onFocus = () => {}, onOTPChange}) => {

    const handleOTPChange = (text) => {
        onOTPChange(text); // Pass the OTP value to the parent component
    };

    return (
        <View style={style.container}>
            <OtpInput numberOfDigits={6} 
            autoFocusOnLoad
            focusStickBlinkingDuration={500}
            onTextChange={handleOTPChange}
            onFilled={(text) => console.log(`OTP is ${text}`)}
            

            theme={{
                containerStyle: style.bdInput,
                inputsContainerStyle: style.inputsContainer,
                pinCodeContainerStyle: style.pinCodeContainer,
                pinCodeTextStyle: style.pinCodeText,
                focusStickStyle: style.focusStick,
                focusedPinCodeContainerStyle: style.activePinCodeContainer,
            }}
        />

            { error && <Text style={style.errmsg}>{error}</Text> }
        </View>
    );

};

const style = StyleSheet.create({
    bdInput: {
        flexDirection: "row",
        marginHorizontal: 10,
        marginTop: 25,
        marginBottom: 15,
    },
    inputsContainer: {
        flexDirection: "row",
        flex: 1,
        justifyContent: "space-between",
    },
    pinCodeContainer: {
        borderWidth: 1,
        borderRadius: 10,
        borderColor: "#22313F",
        // backgroundColor: "lightblue",
        height: 60,
        width: 44,
        justifyContent: "center",
        alignItems: "center",
    },
    pinCodeText: {
        fontSize: 28,
        fontFamily: 'CeraPro-Regular',
        // color: "white",
    },
    hiddenInput: {
        ...StyleSheet.absoluteFillObject,
        opacity: 0.01,
    },
    focusStick: {
        width: 2,
        height: 30,
        backgroundColor: "#22313F",
    },

    activePinCodeContainer:{
        borderColor: "#8DC6FF",
        borderWidth: 3,
    },

    errmsg: {
        position: "absolute",
        marginTop: 90,
        marginLeft: 20,
        color: "red",
        fontSize: 12,
        fontFamily: "CeraPro-Regular",
    }
});

export default OTPInputField;
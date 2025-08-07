// IMPORTS
import { SafeAreaView, 
    StyleSheet, 
    View, 
    Image,
    ScrollView,
    Text, 
    TouchableOpacity} from 'react-native';
import React from 'react';
import { useRoute } from "@react-navigation/native"

// COMPONENTS   
import Input from '../components/input';
import OTPInputField from '../components/OTPInputField';
import Button from '../components/button';


// Verification
const Verification = ({navigation}) => {

    const route = useRoute();
    const email = route.params?.email
    // GET VALUE HERE
    const [inputs, setInputs] = React.useState({
        otp: '',
    });

    // Error msg
    const [error, setError] = React.useState({});

    // HANDLES
    const handleOnChange = (text, input) => {
        setInputs((prevState) => ({ ...prevState, [input] : text }));
    }

    const handleError = (text, input) => {
        setError((prevState) => ({ ...prevState, [input] : text }));
    }

    const handleOTPChange = (otp) => {
        setInputs((prevState) => ({ ...prevState, otp: otp }));
    };

    // VALIDATE
    const validate = () => {
        console.log("validate");
        console.log(inputs);
        console.log(otpcode);

        let isValid = false;

        if(!inputs.otp){
            handleError("OTP is required!", "otp");
            isValid = false;

        }
        // IF OPT DOES NOT MATCH
        // else if(inputs.otp != otpcode){
        //     handleError("OTP code is invalid!", "otpcode");
        //     isValid = false;
        // }
        else{
            isValid = true;
        }

        if(isValid){
            confirm();
        }
    };

    const confirm = () =>{
        navigation.navigate("ResetPass");
    }



  return (
    <SafeAreaView style={style.container}>

      <View style={style.header}>
        <Text style={style.headerText}>Enter 6-digit{"\n"}Recovery Code</Text>
      </View>

      <View style={style.content}>
        <Text style={style.txtContent}>
            The recovery code was sent to <Text style={style.email}>{email}</Text>. 
            Please enter the code to reset the password
        </Text>
      </View>

      {/* OTP */}
      <View style={style.formGroup}>
        <OTPInputField
            onChangeText={(text) => handleOnChange(text, "otp")}
            onOTPChange={handleOTPChange}
            onFocus={() => handleError(null, "otp")}
            error={error.otp}
         />

      </View>

       {/* BUTTON */}
      <View style={style.btnGroup}>
          <Button title="Continue" onPress={validate} />
      </View>
      

    </SafeAreaView>
  );
}


const style = StyleSheet.create({
    container:{
        backgroundColor: 'white',
        flex: 1,
        padding: 15,
    },

    header:{
        marginVertical: 20,
        marginHorizontal: 5,

    },

    content:{
        marginVertical: 15,
        marginHorizontal: 5,
        
    },

    formGroup:{
        marginHorizontal: 10,
    },

    txtContent:{
        fontSize: 14,
        fontFamily: "CeraPro-Light",
        lineHeight: 20,

    },


    email:{
        fontFamily: "CeraPro-Bold",
    },

    headerText:{
        fontFamily: "CeraPro-Regular",
        fontSize: 36,

    },

    btnGroup:{
        alignSelf: "center",
        marginTop: 15,
    },
    
});


export default Verification;
import Icon from 'react-native-vector-icons/MaterialIcons';

import React, { useState } from 'react';
import { 
    StyleSheet, 
    View, 
    Text,
    TextInput,
    KeyboardAvoidingView    
} from "react-native";




const InputShort = ({label, error, password,  onFocus = () => {}, ...props}) => {
    
    const [hidePassword, setHidePassword] = useState(password);
    const [isFocused, setFocused] = useState(false);



    return (
        <KeyboardAvoidingView style={style.container}>

        {/* INPUTBOX */}
            <View style={style.formcontainer}> 
            <TextInput style={[style.textInput, isFocused && style.focus]} 
                placeholder={label} 
                secureTextEntry={hidePassword}
                {...props} 
                onFocus={ () => {
                    onFocus();
                    setFocused(true);
                }}
                onBlur={ () => setFocused(false) }
            />
            
            {/* EYE */}
            { 
                
                password && <Icon onPress={() => setHidePassword(!hidePassword)} 
                name={hidePassword ? "visibility" : "visibility-off"} style={style.icon}/>
            }
            </View>
            
            { error && <Text style={style.errmsg}>{error}</Text> }
        </KeyboardAvoidingView>
        
        
    );
};


// STYLESHEET

const style = StyleSheet.create({
    container:{
        margin: 10,
    },

    formcontainer:{
        margin: 0,
        padding: 0,
        flexDirection: "row",

    },
    
    textInput:{
        color: "#000000",
        backgroundColor: "white",
        fontSize: 16,
        paddingVertical: 14,
        paddingHorizontal: 10,
        width: 140,
        height: 48,
        borderColor: "#537FE7",
        borderRadius: 10,
        borderWidth: 1,
        fontFamily: "CeraPro-Regular",
    },
    icon:{
        fontSize: 25,
        position: "absolute",
        top: 0,
        right: 0,
        color: "#8B8D8F",
        marginTop: 10,
        marginRight: 10,
        justifyContent: 'center',
        alignItems: 'center',
    },
    focus:{
        borderColor: "#0B60B0",
        borderWidth: 2,
    },
    errmsg: {
        position: "absolute",
        marginVertical: 50,
        marginLeft: 5,
        color: "red",
        fontSize: 12,
        fontFamily: "CeraPro-Regular",
    }
});


export default InputShort;
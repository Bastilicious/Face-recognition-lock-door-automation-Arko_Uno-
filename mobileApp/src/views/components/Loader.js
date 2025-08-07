// IMPORTS
import { SafeAreaView, 
    StyleSheet, 
    View, 
    Image,
    ScrollView,
    Text, 
    TouchableOpacity,
    useWindowDimensions} from 'react-native';

import {
  BallIndicator,
  BarIndicator,
  DotIndicator,
  MaterialIndicator,
  PacmanIndicator,
  PulseIndicator,
  SkypeIndicator,
  UIActivityIndicator,
  WaveIndicator,
} from 'react-native-indicators';

import React from 'react';


const Loader = ({ text, visible = false }) => {

    const {width, height} = useWindowDimensions();

    return(
        visible && (
            <View style={[style.container, {width, height}]}>
                <View style={style.loader}>
                    <BallIndicator color="#E9F8F9" />
                    <Text>{text}</Text>
                </View>
            </View>

        )
    );
};

const style = StyleSheet.create({
    container:{
        position: "absolute",
        zIndex: 10,
        backgroundColor: "rgba(0, 0, 0, .75)",
        justifyContent: "center",
        width: "100%",
        height: "100%",
    },
    loader:{
        height: 90,
        marginHorizontal: 50,
        borderRadius: 5,
        paddingHorizontal: 20,

    },  
});

export default Loader;

// IMPORTS
import { SafeAreaView, 
    StyleSheet, 
    View, 
    Image,
    ScrollView,
    Text, 
    StatusBar,
    TouchableOpacity} from 'react-native';
import React from 'react';
import Icon from 'react-native-vector-icons/MaterialIcons';

const Log = () =>{

    return(
        <SafeAreaView style={style.container}>
            <View style={style.header}>
                <Text style={style.headerText}>History</Text>
            </View>
            <ScrollView style={style.historyBody}>


                <TouchableOpacity style={style.historyContainer}>
                    <View style={style.historyTab}>
                        <View style={style.iconContainer}>
                            <Icon style={style.icon} name='mail' />
                        </View>
                        <View style={style.textContainer}>
                            <Text style={style.text}>Account Edited</Text>
                        </View>
                        <View style={style.dateContainer}>
                            <Text style={style.smoltext}>March 10, 2023</Text>
                        </View>
                    </View>
                </TouchableOpacity>

                <TouchableOpacity style={style.historyContainer}>
                    <View style={style.historyTab}>
                        <View style={style.iconContainer}>
                            <Icon style={style.icon} name='lock' />
                        </View>
                        <View style={style.textContainer}>
                            <Text style={style.text}>Door Locked Successfuly</Text>
                        </View>
                         <View style={style.dateContainer}>
                            <Text style={style.smoltext}>March 10, 2023</Text>
                        </View>
                    </View>
                </TouchableOpacity>

                <TouchableOpacity style={style.historyContainer}>
                    <View style={style.historyTab}>
                        <View style={style.iconContainer}>
                            <Icon style={style.icon} name='lock-open' />
                        </View>
                        <View style={style.textContainer}>
                            <Text style={style.text}>Door Unlocked Successfuly</Text>
                        </View>
                         <View style={style.dateContainer}>
                            <Text style={style.smoltext}>March 10, 2023</Text>
                        </View>
                    </View>
                </TouchableOpacity>

                <TouchableOpacity style={style.historyContainer}>
                    <View style={style.historyTab}>
                        <View style={style.iconContainer}>
                            <Icon style={style.icon} name='check-circle' />
                        </View>
                        <View style={style.textContainer}>
                            <Text style={style.text}>Approved Request</Text>
                        </View>
                         <View style={style.dateContainer}>
                            <Text style={style.smoltext}>March 10, 2023</Text>
                        </View>
                    </View>
                </TouchableOpacity>

                <TouchableOpacity style={style.historyContainer}>
                    <View style={style.historyTab}>
                        <View style={style.iconContainer}>
                            <Icon style={style.icon} name='pending-actions' />
                        </View>
                        <View style={style.textContainer}>
                            <Text style={style.text}>Pending Request</Text>
                        </View>
                         <View style={style.dateContainer}>
                            <Text style={style.smoltext}>March 10, 2023</Text>
                        </View>
                    </View>
                </TouchableOpacity>

                <TouchableOpacity style={style.historyContainer}>
                    <View style={style.historyTab}>
                        <View style={style.iconContainer}>
                            <Icon style={style.icon} name='group-add' />
                        </View>
                        <View style={style.textContainer}>
                            <Text style={style.text}>Account Added</Text>
                        </View>
                         <View style={style.dateContainer}>
                            <Text style={style.smoltext}>March 10, 2023</Text>
                        </View>
                    </View>
                </TouchableOpacity>

            </ScrollView>
        </SafeAreaView>
    )
};


const style = StyleSheet.create({
    container:{
        backgroundColor: 'white',
        flex: 1,
    },
    header:{
        width: "100%",
        height: 60,
        backgroundColor: "#0A2647",
        justifyContent: "center",
        alignItems: "center"
    },
    
    headerText:{
        fontFamily: "CeraPro-Regular",
        fontSize: 24,
        color: "white",
    },
    historyBody:{
        backgroundColor: "#f6f6f6",
        paddingTop: 10,
    },
    historyContainer:{
        paddingHorizontal: 15,
        flexDirection: "column",
        borderTopWidth: 1,
        borderBottomWidth: 1,
        borderColor: "rgba(0, 0, 0, .1)",
    },

    historyTab:{
        flexDirection: "row",
        paddingVertical: 15,

    },

    iconContainer:{
        marginRight: 7.5,
        backgroundColor: "#0A2647",
        padding: 5,
        borderRadius: 50,

    },
    icon:{
        fontSize: 20,
        color: "white"
    },

    textContainer:{
        flexDirection: "row",
        alignSelf: "center",
        alignContent: "center",
    },

    text:{
        fontSize: 16,
        fontFamily: "CeraPro-Regular",
    },

    dateContainer:{
        flexDirection: "row",
        alignSelf: "center",
        alignContent: "center",
        position: "absolute",
        marginLeft: 280,
    },
    smoltext:{

        fontSize: 12,
        fontFamily: "CeraPro-Light",
        color: "rgba(0, 0, 0, .9)",

    },
})

export default Log;
import {Fragment,useCallback,useContext,useEffect,useRef} from "react"
import {Box as RadixThemesBox,Button as RadixThemesButton,Container as RadixThemesContainer,Flex as RadixThemesFlex,Text as RadixThemesText} from "@radix-ui/themes"
import {ClientSide,EventLoopContext,StateContexts} from "$/utils/context"
import {ReflexEvent,isTrue,refs} from "$/utils/state"
import {jsx} from "@emotion/react"

const Moment = ClientSide(() => import('react-moment').then((mod) => mod.default.default ?? mod.default))


function Moment_44fdf59a663c453707a265b30104e5b2 () {
  const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_change_5e9c494713a1564d32392089a4b32678 = useCallback(((_ev_0) => (addEvents([(ReflexEvent("reflex___state____state.app2___app2____state.update_ball_position", ({  }), ({  })))], [_ev_0], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(Moment,{format:"",interval:50,key:"reflex___state____state__app2___app2____state.is_playing_rx_state_",onChange:on_change_5e9c494713a1564d32392089a4b32678},)
  )
}


function Fragment_333f51b997a6c5e489399abb9d240842 () {
  const reflex___state____state__app2___app2____state = useContext(StateContexts.reflex___state____state__app2___app2____state)



  return (
    jsx(Fragment,{},((reflex___state____state__app2___app2____state.is_playing_rx_state_ && !(reflex___state____state__app2___app2____state.game_over_rx_state_))?(jsx(Fragment,{},jsx(RadixThemesBox,{css:({ ["display"] : "none" })},jsx(Moment_44fdf59a663c453707a265b30104e5b2,{},)))):(jsx(Fragment,{},))))
  )
}


function Text_6ab023a8c3987efa2c7eb6530920a671 () {
  const ref_score_display = useRef(null); refs["ref_score_display"] = ref_score_display;
const reflex___state____state__app2___app2____state = useContext(StateContexts.reflex___state____state__app2___app2____state)



  return (
    jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "1.5em", ["marginBottom"] : "1em" }),id:"score_display",ref:ref_score_display},("Score: "+reflex___state____state__app2___app2____state.score_rx_state_))
  )
}


function Box_32311f39c33c61e33e19ecb41f2de1c8 () {
  const ref_paddle = useRef(null); refs["ref_paddle"] = ref_paddle;
const reflex___state____state__app2___app2____state = useContext(StateContexts.reflex___state____state__app2___app2____state)



  return (
    jsx(RadixThemesBox,{css:({ ["width"] : "calc(80 / 400 * 100%)", ["height"] : "calc(10 / 400 * 100%)", ["backgroundColor"] : "blue", ["position"] : "absolute", ["bottom"] : "calc(10 / 400 * 100%)", ["left"] : ("calc("+reflex___state____state__app2___app2____state.paddle_x_rx_state_+" / 400 * 100%)") }),id:"paddle",ref:ref_paddle},)
  )
}


function Box_6cff0added63f1041b45abf0079940eb () {
  const ref_ball = useRef(null); refs["ref_ball"] = ref_ball;
const reflex___state____state__app2___app2____state = useContext(StateContexts.reflex___state____state__app2___app2____state)



  return (
    jsx(RadixThemesBox,{css:({ ["width"] : "calc(15 / 400 * 100%)", ["height"] : "calc(15 / 400 * 100%)", ["backgroundColor"] : "red", ["borderRadius"] : "50%", ["position"] : "absolute", ["bottom"] : ("calc("+reflex___state____state__app2___app2____state.ball_y_rx_state_+" / 400 * 100%)"), ["left"] : ("calc("+reflex___state____state__app2___app2____state.ball_x_rx_state_+" / 400 * 100%)") }),id:"ball",ref:ref_ball},)
  )
}


function Button_9e4cd47aa02daac5d7a9cabe0d89b68b () {
  const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_click_213fd5716fb813cc6acc4d760ec38727 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.app2___app2____state.start_game", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(RadixThemesButton,{css:({ ["marginTop"] : "1em" }),onClick:on_click_213fd5716fb813cc6acc4d760ec38727},"Restart Game")
  )
}


function Button_70b6c95fccd0cf391a70b9625bfc0b8e () {
  const ref_start_button = useRef(null); refs["ref_start_button"] = ref_start_button;
const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_click_213fd5716fb813cc6acc4d760ec38727 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.app2___app2____state.start_game", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(RadixThemesButton,{css:({ ["fontSize"] : "2em", ["marginTop"] : "1em", ["color"] : "blue" }),id:"start_button",onClick:on_click_213fd5716fb813cc6acc4d760ec38727,ref:ref_start_button},"Press to Start!")
  )
}


function Fragment_c09ac79169c2a0d0755d769b121b33a7 () {
  const reflex___state____state__app2___app2____state = useContext(StateContexts.reflex___state____state__app2___app2____state)



  return (
    jsx(Fragment,{},(!(reflex___state____state__app2___app2____state.is_playing_rx_state_)?(jsx(Fragment,{},jsx(Button_70b6c95fccd0cf391a70b9625bfc0b8e,{},))):(jsx(Fragment,{},jsx(RadixThemesBox,{},)))))
  )
}


function Fragment_726314a3406b85402708eb8a0a8a0ca4 () {
  const reflex___state____state__app2___app2____state = useContext(StateContexts.reflex___state____state__app2___app2____state)
const ref_game_message = useRef(null); refs["ref_game_message"] = ref_game_message;



  return (
    jsx(Fragment,{},(reflex___state____state__app2___app2____state.game_over_rx_state_?(jsx(Fragment,{},jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"column",gap:"3"},jsx(RadixThemesText,{as:"p",css:({ ["fontSize"] : "2em", ["marginTop"] : "1em", ["color"] : "red" }),id:"game_message",ref:ref_game_message},"Game Over!"),jsx(Button_9e4cd47aa02daac5d7a9cabe0d89b68b,{},)))):(jsx(Fragment_c09ac79169c2a0d0755d769b121b33a7,{},))))
  )
}


function Button_07c4ed3b0bc255b9e324392d3ecbc179 () {
  const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_click_e6fd01013fdb830178beeb0d9bee0119 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.app2___app2____state.move_paddle_left", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(RadixThemesButton,{onClick:on_click_e6fd01013fdb830178beeb0d9bee0119},"Left")
  )
}


function Button_8f89cc07b7b1929885e1cdba2ab4c156 () {
  const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_click_fc8281f52e04570a06a055fb68da1c69 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.app2___app2____state.move_paddle_right", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(RadixThemesButton,{onClick:on_click_fc8281f52e04570a06a055fb68da1c69},"Right")
  )
}


function Fragment_2d4228cc6b84734a1d589c5285d0cef2 () {
  const reflex___state____state__app2___app2____state = useContext(StateContexts.reflex___state____state__app2___app2____state)



  return (
    jsx(Fragment,{},((reflex___state____state__app2___app2____state.is_playing_rx_state_ && !(reflex___state____state__app2___app2____state.game_over_rx_state_))?(jsx(Fragment,{},jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",css:({ ["marginTop"] : "1em" }),direction:"row",gap:"2"},jsx(Button_07c4ed3b0bc255b9e324392d3ecbc179,{},),jsx(Button_8f89cc07b7b1929885e1cdba2ab4c156,{},)))):(jsx(Fragment,{},jsx(RadixThemesBox,{},)))))
  )
}


function Container_3da576a9173e8a15eb75877af72377bf () {
  
                useEffect(() => {
                    ((...args) => (addEvents([(ReflexEvent("reflex___state____state.app2___app2____state.reset_game_state", ({  }), ({  })))], args, ({  }))))()
                    return () => {
                        
                    }
                }, []);
const [addEvents, connectErrors] = useContext(EventLoopContext);
const ref_game_area = useRef(null); refs["ref_game_area"] = ref_game_area;



  return (
    jsx(RadixThemesContainer,{css:({ ["padding"] : "16px", ["fluid"] : true }),size:"3"},jsx(RadixThemesFlex,{css:({ ["display"] : "flex", ["alignItems"] : "center", ["justifyContent"] : "center" })},jsx(Fragment_333f51b997a6c5e489399abb9d240842,{},),jsx(RadixThemesFlex,{align:"center",className:"rx-Stack",css:({ ["width"] : "100%" }),direction:"column",gap:"3"},jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",css:({ ["width"] : "100%" }),direction:"row",justify:"end",gap:"3"},jsx(Text_6ab023a8c3987efa2c7eb6530920a671,{},)),jsx(RadixThemesBox,{css:({ ["width"] : "100%", ["maxWidth"] : "400px", ["aspectRatio"] : "1", ["border"] : "2px solid black", ["backgroundColor"] : "lightgray", ["position"] : "relative", ["overflow"] : "hidden" }),id:"game_area",ref:ref_game_area},jsx(Box_32311f39c33c61e33e19ecb41f2de1c8,{},),jsx(Box_6cff0added63f1041b45abf0079940eb,{},)),jsx(Fragment_726314a3406b85402708eb8a0a8a0ca4,{},),jsx(Fragment_2d4228cc6b84734a1d589c5285d0cef2,{},))))
  )
}


export default function Component() {





  return (
    jsx(Fragment,{},jsx(Container_3da576a9173e8a15eb75877af72377bf,{},),jsx("title",{},"App2 | Index"),jsx("meta",{content:"favicon.ico",property:"og:image"},))
  )
}
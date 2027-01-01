# expoe as duracoes dos fonemas: kokoro-v1.0.onnx -> kt.onnx
import onnx
from onnx import helper,TensorProto
m=onnx.load('kokoro-v1.0.onnx');m.graph.node.append(helper.make_node('Identity',['/encoder/Cast_output_0'],['duration']))
m.graph.output.append(helper.make_tensor_value_info('duration',TensorProto.INT64,None));onnx.save(m,'kt.onnx')

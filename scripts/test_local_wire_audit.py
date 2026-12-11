import unittest
from local_wire_geometry import connected_path_lengths, point_segment_distance, unconnected_non_nc_pins

def s(a,b,c,d,group='g'):
    return {'x1':a,'y1':b,'x2':c,'y2':d,'group':group,'len':abs(c-a)+abs(d-b)}

class LocalWireAuditTests(unittest.TestCase):
    def test_disconnected_same_group_not_one_long_path(self):
        self.assertEqual(sorted(connected_path_lengths([s(0,0,10,0),s(30,0,40,0)]).values()),[10,10])
    def test_split_line_is_still_one_path(self):
        self.assertEqual(list(connected_path_lengths([s(0,0,10,0),s(10,0,20,0)]).values()),[20])
    def test_t_branch_rejoins(self):
        self.assertEqual(list(connected_path_lengths([s(0,0,20,0),s(10,0,10,10)]).values()),[30])
    def test_different_groups_do_not_join_at_crossing(self):
        self.assertEqual(sorted(connected_path_lengths([s(0,0,20,0),s(10,-10,10,10,'h')]).values()),[20,20])
    def test_distance_to_segment_not_endpoint(self):
        self.assertEqual(point_segment_distance(5,2,s(0,0,10,0)),2)
    def test_primitive_id_does_not_prove_pin_connected(self):
        components={'C9':{'pins':[{'n':'1','pid':'present','nc':False}]}}
        self.assertEqual(unconnected_non_nc_pins(components,{'C9.1':('',False)}),['C9.1'])
    def test_explicit_nc_and_connected_net_are_not_floating(self):
        components={'U1':{'pins':[{'n':'1','nc':True},{'n':'2','nc':False}]}}
        self.assertEqual(unconnected_non_nc_pins(components,{'U1.2':('3V3',False)}),[])

if __name__=='__main__':unittest.main()
